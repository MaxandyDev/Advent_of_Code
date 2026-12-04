using System.IO;

string inp = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay4\\input.txt";
string inpTest = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay4\\test.txt";
string inpTest2 = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay4\\test2.txt";

// Farben: Rot, Orange, Gelb, Grün, Blau, Violett
//  rgbrgbrgbr  --> rgb         --> 3 Befehle
//  ?rv         --> vrv         --> 2 Befehle
//  o??v???y    --> ovyvoovy    --> 5 Befehle
//  ??bg?v??    --> bvbgbvbg    --> 4 Befehle
//  ??b?????    --> bbbbbbbb    --> 1 Befehl
//  ???         --> egal        --> 1 Befehl

// Gesamt 16 Befehle

List<char> Chars = ['r', 'o', 'y', 'g', 'b', 'v'];

void Task1()
{
    var f = File.ReadAllLines(inp);
    int count = 0;
    foreach (var line in f)
    {
        count += FindShortestPatternLength(line.Trim());
    }

    Console.WriteLine(count);

}

int FindShortestPatternLength(string line)
{
    if (string.IsNullOrEmpty(line))
        return 0;

    for (int patternLength = 1; patternLength <= line.Length; patternLength++)
    {
        char[] pattern = new char[patternLength];
        bool valid = true;

        for (int i = 0; i < line.Length; i++)
        {
            char current = line[i];

            if (current == '?')
                continue;

            int patternIndex = i % patternLength;

            if (pattern[patternIndex] == '\0')
            {
                pattern[patternIndex] = current;
            }
            else if (pattern[patternIndex] != current)
            {
                valid = false;
                break;
            }
        }

        if (valid)
            return patternLength;
    }

    return line.Length;
}


void Task2()
{
    var f = File.ReadAllLines(inp);
    string code = String.Empty;
    foreach (var line in f)
    {
        code += line.Trim();
    }

    Console.WriteLine(FindShortestPatternLength(code));
}


Task1();
Task2();