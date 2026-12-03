using System.IO;

string inp = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay3\\input.txt";
string inpTest = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay3\\inputTest.txt";

var f = File.ReadAllLines(inp);

List<List<char>> Coordinates = new List<List<char>>();

int i = 0;
long count = 0;

foreach (var line in f)
{
    Coordinates.Add(new List<char>());
    foreach (var c in line)
    {
        Coordinates[i].Add(c);
    }
    i++;
}


//foreach (var l in Coordinates)
//{
//    foreach (var c in l)
//    {
//        Console.Write(c);
//    }
//    Console.WriteLine();
//}

for (int x = 0; x < Coordinates.Count; x++)
{
    for (int y = 0; y < Coordinates[x].Count; y++)
    {
        if (Coordinates[x][y] == '#')
        {
            for (int TR = y + 1; TR < Coordinates[x].Count; TR++)
            {
                if (Coordinates[x][TR] == '#')
                {
                    int size = TR - y;

                    if (IsSquare(
                        IsTree(Coordinates, x + size, y),
                        IsTree(Coordinates, x + size, TR)
                    ))
                    {
                        count++;
                    }
                }
            }
        }
    }
}

Console.WriteLine(count);


static int NextTree(List<char> line, int pos)
{
    for (var x = pos + 1; x < line.Count; x++)
    {
        if (line[x] == '#')
        {
            return x;
        }
    }
    return -1;
}

static bool IsTree(List<List<char>> map, int x, int y)
{
    if (x < 0 || x >= map.Count)
        return false;

    if (y < 0 || y >= map[x].Count)
        return false;

    return map[x][y] == '#';
}

static bool IsSquare(bool DL, bool DR)
{
    if (DL && DR)
            { return true; }
    else
            { return false; }
}