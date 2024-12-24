#!/usr/bin/env python3

import sys

from aoc.grid import Grid


class GardenRegion(object):

    def __init__(self, garden_map, plant_type, plots: list[tuple[int, int]]):
        self._garden_map = garden_map
        self._plant_type = plant_type
        self._plots = []
        for p in plots:
            self._plots.append(p)

    def add_plot(self, plot: tuple[int, int]) -> None:
        self._plots.append(plot)

    def adjacent(self, plot: tuple[int, int], str, checked=[]) -> bool:
        # Determine if plot is adjacent to current region.
        # How to do this... See if `plot` touches any of the existing plots in
        # the region.
        # Unfortunately current implementation is dependent on order that the
        # plot is read... Need to do some kind of recursive search I think to
        # see if there is a connection.

        print(f"Testing if {plot[0]},{plot[1]} is in {self._plots} region")
        # Calculate the four neighbors to `plot`
        n = (plot[0], plot[1] - 1)
        e = (plot[0] + 1, plot[1])
        s = (plot[0], plot[1] + 1)
        w = (plot[0] - 1, plot[1])

        # If one of the neighbors is in the region, this is adjacent
        # Also check the grid to see if it's the same plot type.
        inside = False
        for a in [n, e, s, w]:
            if a in self._plots:
                print("IT IS!")
                return True
            elif (
                a in self._garden_map.keys()
                and self._garden_map[*a] == self._plant_type
                and a not in checked
            ):
                # See if it eventually leads to one that is in there...
                checked.append(a)
                inside |= self.adjacent(a, plant_type, checked)

        return inside

    @property
    def plant_type(self) -> str:
        return self._plant_type

    def __repr__(self) -> str:
        return self._plant_type

    def area(self) -> int:
        return len(self._plots)

    def perimeter(self) -> int:
        perimeter = 0

        for plot in self._plots:
            # The perimeter of a plot is a count of the sides that are
            # "exposed".
            n = [plot[0], plot[1] - 1]
            e = [plot[0] + 1, plot[1]]
            s = [plot[0], plot[1] + 1]
            w = [plot[0] - 1, plot[1]]
            # print(f"Looking at plot {plot[0], plot[1]}")
            for adjacent in [n, e, s, w]:
                if (
                    adjacent[0] >= 0
                    and adjacent[0] < self._garden_map.width
                    and adjacent[1] >= 0
                    and adjacent[1] < self._garden_map.height
                ):
                    if self._garden_map[*adjacent] != self._plant_type:
                        perimeter += 1
                else:
                    # print("Edge outside of range, add perimeter")
                    perimeter += 1

        return perimeter

    def __contains__(self, key) -> bool:
        if key in self._plots:
            return True
        return False


def add_plot_to_region(
    plot: tuple[int, int],
    plant_type,
    regions: list[GardenRegion],
    region,
    garden_map,
):

    # Get the plant type.
    # plant_type = garden_map[plot]

    # Find all adjacent plots that are the same type.
    n = (plot[0], plot[1] - 1)
    e = (plot[0] + 1, plot[1])
    s = (plot[0], plot[1] + 1)
    w = (plot[0] - 1, plot[1])

    adjacent_regions = [n, e, w, s, plot]
    for r in adjacent_regions:
        if r in garden_map and garden_map[r] == plant_type and r not in region:
            region.append(r)
            add_plot_to_region(r, plant_type, regions, region, garden_map)


string_input = sys.stdin.read().strip()

garden_map = Grid(string_input)

# Lets find each plot in the garden map.
# Go step by step through the map and create or add contiguous regions.
regions: list[GardenRegion] = []
for row in range(garden_map.height):
    for column in range(garden_map.width):

        plant_type = garden_map[column, row]

        # print(f"Looking at {column}, {row}: {plant_type}")
        region = []
        add_plot_to_region(
            (column, row), plant_type, regions, region, garden_map
        )

        # At this point valid_adjacent_regions are connection plots that are the
        # same plant type.
        # See if this region is already in regions.
        exists = False
        for r in regions:
            if plant_type == r.plant_type:
                # See if any of the plots are already in this region.
                for plot in region:
                    if plot in r:
                        exists = True

        if not exists:
            regions.append(GardenRegion(garden_map, plant_type, region))

print(regions)
price = 0
for r in regions:
    print(f"{r}, {r.area()}, {r.perimeter()}")
    price += r.area() * r.perimeter()

print(price)

# Need to take a point, recursively search around it following all the points
# of the same type. See if the point can be tracked down to a region already in
# the list. If it can, add to the existing region. If it can't, create a new
# region.
