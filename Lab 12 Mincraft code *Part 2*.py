from mcpi_addons.minecraft import Minecraft
mc = Minecraft.create()

x = input("X Coordinate: ")
y = input("Y Coordinate: ")
z = input("Z Coordinate: ")

x = int(x)
y = int(y)
z = int(z)

a = input("Length:")
b = input("Width:")
c = input("Height:")

a = int(a)
b = int(b)
c = int(c)

mc.setBlocks(x, y, z, x + b, y + c, z + a, 3)
mc.setBlocks(x + 1, y, z+1, x + b - 1, y + c - 1, z + a - 1, 0)

 


