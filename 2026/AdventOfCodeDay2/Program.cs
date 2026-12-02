using System.Drawing;
using System.IO;
using System.Text;

string inp = "D:\\coding\\Advent_of_Code\\2026\\AdventOfCodeDay2\\input.txt";
var f = File.ReadAllLines(inp);

char red = 'r';
char yellow = 'y';
char green = 'g';
char blue = 'b';
char violet  = 'v';
char orange = 'o';

bool init = false;
long steps = 0;

List<char> p = [red, orange, yellow, green, blue, violet];

int currentPos = 0;
int indexNext = 0;
char currentColor = 'r';
void Aufgabe1()
{
    foreach (var line in f)
    {
        foreach (var c in line)
        {
            if (!init)
            {
                currentPos = 0;
                indexNext = p.IndexOf(c);
                if (currentColor == c)
                {
                    steps += 6;
                }
                else
                {
                    steps += indexNext - currentPos;
                }

                init = true;
            }
            else
            {
                int l = p.Count();
                indexNext = p.IndexOf(c);
                if (currentColor == c)
                {
                    steps += 6;
                }
                else
                {
                    if (currentPos > indexNext)
                    {
                        steps += l - currentPos + indexNext;
                    }
                    else
                    {
                        steps += indexNext - currentPos;
                    }
                }
            }

            currentColor = c;
            currentPos = indexNext;

        }
    }
    Console.WriteLine(steps);
}

void Aufgabe2()
{
    List<char> Input = new List<char>();

    foreach (var line in f)
    {
        foreach (var c in line)
        {
            Input.Add(c);
        }
    }

    long steps = 0;
    int currentPos = 0;

    while (Input.Count > 0)
    {
        int maxDistance = -1;
        char bestColor = ' ';

        foreach (var color in p)
        {
            if (Input.Contains(color))
            {
                int nextPos = p.IndexOf(color);

                int distance = (nextPos - currentPos + 6) % 6;

                if (distance == 0)
                    distance = 6;

                if (distance > maxDistance)
                {
                    maxDistance = distance;
                    bestColor = color;
                }
            }
        }

        steps += maxDistance;

        Input.Remove(bestColor);

        currentPos = p.IndexOf(bestColor);
    }

    Console.WriteLine(steps);
}

Aufgabe2();