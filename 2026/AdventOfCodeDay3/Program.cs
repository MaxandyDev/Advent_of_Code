using System.IO;

string inp = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay3\\input.txt";
string inpTest = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay3\\inputTest.txt";
string inpTest2 = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay3\\inputTest2.txt";

static void Part1(string input)
{
    var f = File.ReadAllLines(input);

    List<List<char>> Coordinates = new List<List<char>>();

    foreach (var line in f)
        Coordinates.Add(line.ToList());

    long count = 0;

    for (int x = 0; x < Coordinates.Count; x++)
    {
        for (int y = 0; y < Coordinates[x].Count; y++)
        {
            if (Coordinates[x][y] != '#')
                continue;

            for (int TR = y + 1; TR < Coordinates[x].Count; TR++)
            {
                if (Coordinates[x][TR] == '#')
                {
                    int size = TR - y;

                    if (IsTree(Coordinates, x + size, y) &&
                        IsTree(Coordinates, x + size, TR))
                    {
                        count++;
                    }
                }
            }
        }
    }

    Console.WriteLine($"Part 1: {count}");
}


static void Part2(string input)
{
    var f = File.ReadAllLines(input);

    List<List<char>> Coordinates = new List<List<char>>();

    foreach (var line in f)
        Coordinates.Add(line.ToList());

    long count = 0;

    for (int x1 = 0; x1 < Coordinates.Count; x1++)
    {
        for (int y1 = 0; y1 < Coordinates[x1].Count; y1++)
        {
            if (Coordinates[x1][y1] != '#')
                continue;

            for (int x2 = 0; x2 < Coordinates.Count; x2++)
            {
                for (int y2 = 0; y2 < Coordinates[x2].Count; y2++)
                {
                    if (Coordinates[x2][y2] != '#')
                        continue;

                    if (x1 == x2 && y1 == y2)
                        continue;

                    int dx = x2 - x1;
                    int dy = y2 - y1;

                    int x3 = x2 - dy;
                    int y3 = y2 + dx;

                    int x4 = x1 - dy;
                    int y4 = y1 + dx;

                    if (IsTree(Coordinates, x3, y3) &&
                        IsTree(Coordinates, x4, y4))
                    {
                        count++;
                    }
                }
            }
        }
    }

    Console.WriteLine($"Part 2: {count / 4}");
}

static bool IsTree(List<List<char>> map, int x, int y)
{
    if (x < 0 || x >= map.Count)
        return false;

    if (y < 0 || y >= map[x].Count)
        return false;

    return map[x][y] == '#';
}

Part1(inp);
Part2(inp);