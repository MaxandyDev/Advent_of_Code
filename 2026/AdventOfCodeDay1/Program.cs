using System.IO;
using System.Text;

string inp = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay1\\input.txt";
var f = File.ReadAllLines(inp);

Dictionary <string, int> count = new Dictionary< string, int>();

foreach (string line in f)
{
    count[line] = count.TryGetValue(line, out int value) ? value + 1 : 1;
}

var sums = count
    .OrderByDescending(x => x.Value)
    .Take(3)
    .ToList();

foreach (var z in sums)
{
    Console.WriteLine($"{z.Key}: {z.Value}");
}

var sums2 = count
    .OrderBy(x => x.Value)
    .Take(3)
    .ToList();

foreach (var z in sums2)
{
    Console.WriteLine($"{z.Key}: {z.Value}");
}