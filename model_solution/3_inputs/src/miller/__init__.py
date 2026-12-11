import argparse
import tomllib

import matplotlib.pyplot as plt
from numpy import *


def flux_surface(A=2.2, kappa=1.5, delta=0.3, R0=2.5):
    """Compute the flux surface"""
    theta = linspace(0, 2 * pi)
    r = R0 / A
    R_s = R0 + r * cos(theta + (arcsin(delta) * sin(theta)))
    Z_s = kappa * r * sin(theta)
    return R_s, Z_s


def plot_surface(R_s, Z_s, savefig=True, output_filename="miller.png"):
    """Plot the flux surface"""
    plt.plot(R_s, Z_s)
    plt.axis("equal")
    plt.xlabel("R [m]")
    plt.ylabel("Z [m]")
    if savefig:
        plt.savefig(output_filename)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--A", type=float, default=2.2)
    parser.add_argument("--kappa", type=float, default=1.5)
    parser.add_argument("--delta", type=float, default=0.3)
    parser.add_argument("--R0", type=float, default=2.5)
    parser.add_argument("--output", default="miller.png")
    parser.add_argument("--filename", default=None)

    args = parser.parse_args()

    if args.filename is not None:
        # Read input file
        with open(args.filename, "rb") as f:
            data = tomllib.load(f)

        miller = data["miller"]
        R_s, Z_s = flux_surface(miller["A"], miller["kappa"], miller["delta"], miller["R0"])
    else:
        # No input file, use command line options
        R_s, Z_s = flux_surface(args.A, args.kappa, args.delta, args.R0)

    plot_surface(R_s, Z_s, True, args.output)


if __name__ == "__main__":
    main()
