"""Print one reusable character-lock formula for a short animated story."""

FORMULA = """NIA-LOCK(original): Nia,9,round face,amber eyes,left-cheek mole,black bob+red clip,teal hoodie/cream shorts/red sneakers,3.5-head; #0F766E/#FFF7E0/#DC2626.
1 SHEET front/side/back/3-4+6 faces+walk/point/sit,white,1 seed;best4=refs;LoRA/adapter if avail(15img,trigger nia9)else char-ref.8/shot.
2 SHOT='nia9+anchors verbatim+[action/pose/face]+[place+3 fixed props]+[shot/lens/move]+key-left,flat2D,clean line';NEG='new face/hair/outfit,extra fingers,morph,text,photo'.
3 LOCK seed4217,16:9,24fps,5s;swap action/camera only,never reword anchors;same wardrobe/props/bg/scene;img2vid from last frame/match-cut;reject mole/clip/shoe shift.
4 VOICE freeze TTS/clone(girl,bright,pitch+2,rate.95);<=14w/5s;dialogue first,lip-sync final WAV;amb-24dB,music-18 duck-6,SFX on action.
5 QC edit>deflicker>inpaint hands>upscale2x>interp.if choppy;1080p H264 CRF16,AAC320k,-14LUFS.
FIX drift:ref up,motion down|flicker:seed+frame-chain|lips:shorten,resync|outfit:anchors+neg,regen."""

def main() -> None:
    assert len(FORMULA) <= 1000, len(FORMULA)
    print(FORMULA)

if __name__ == "__main__":
    main()
