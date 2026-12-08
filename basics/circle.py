"""基础练习：计算圆的周长和面积。

运行：python -m basics.circle
"""

import math


def perimeter(radius: float) -> float:
    """圆周长 C = 2πr。"""
    return round(2 * math.pi * radius, 4)


def area(radius: float) -> float:
    """圆面积 S = πr²。"""
    return round(math.pi * radius ** 2, 4)


def main() -> None:
    radius = 5
    print(f"半径 {radius} 的圆：")
    print(f"  周长 = {perimeter(radius)}")
    print(f"  面积 = {area(radius)}")


if __name__ == "__main__":
    main()
