
package main

import (
    "flag"
    "fmt"
    "math/rand"
    "os"
    "path/filepath"
    "time"
    "encoding/csv"
)

// NOTE: Simplified CSV generator placeholder (fast to run anywhere).
// You can swap to Parquet with a library later.
func main() {
    rows := flag.Int("rows", 100000, "number of rows")
    out := flag.String("out", "datasets/100m", "output directory")
    flag.Parse()

    if err := os.MkdirAll(*out, 0o755); err != nil { panic(err) }
    fn := filepath.Join(*out, "events.csv")
    f, err := os.Create(fn); if err != nil { panic(err) }
    defer f.Close()
    w := csv.NewWriter(f)
    defer w.Flush()

    // header
    w.Write([]string{"ts","user_id","video_id","watch_seconds","country"})

    rnd := rand.New(rand.NewSource(time.Now().UnixNano()))
    countries := []string{"US","IN","BR","DE","JP","GB"}
    now := time.Now().UTC()

    for i := 0; i < *rows; i++ {
        ts := now.Add(time.Duration(-rnd.Intn(86400)) * time.Second).Format(time.RFC3339)
        uid := fmt.Sprintf("user-%d", rnd.Intn(100000))
        vid := fmt.Sprintf("vid-%d", rnd.Intn(500000))
        ws := fmt.Sprintf("%.3f", rnd.Float64()*60.0)
        c := countries[rnd.Intn(len(countries))]
        w.Write([]string{ts, uid, vid, ws, c})
    }
    fmt.Printf("wrote %d rows to %s\n", *rows, fn)
}
