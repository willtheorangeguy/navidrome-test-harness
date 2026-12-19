package main

import (
	"github.com/navidrome/navidrome/plugins/pdk/go/pdk"
	"github.com/navidrome/navidrome/plugins/pdk/go/scrobbler"
)

type observer struct{}

func (observer) IsAuthorized(scrobbler.IsAuthorizedRequest) (bool, error) { return true, nil }
func (observer) NowPlaying(scrobbler.NowPlayingRequest) error             { return nil }
func (observer) Scrobble(event scrobbler.ScrobbleRequest) error {
	pdk.Log(pdk.LogInfo, "ORBIT user="+event.Username+" track="+event.Track.ID)
	return nil
}
func init()                                                           { scrobbler.Register(observer{}) }
func main()                                                           {}
func (observer) PlaybackReport(scrobbler.PlaybackReportRequest) error { return nil }
