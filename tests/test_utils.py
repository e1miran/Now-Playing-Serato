
#!/usr/bin/env python3
''' test utils not covered elsewhere '''

from unittest.mock import Mock

import nowplaying.utils  # pylint: disable=import-error


def results(expected, metadata):
    ''' take a metadata result and compare to expected '''
    for expkey in expected:
        assert expkey in metadata
        assert expected[expkey] == metadata[expkey]
        del metadata[expkey]
    assert metadata == {}


def test_songsubst1(bootstrap):
    ''' test file name substition1 '''
    config = bootstrap
    config.cparser.setValue('quirks/filesubst', True)
    config.cparser.setValue('quirks/filesubstin', '/songs')
    config.cparser.setValue('quirks/filesubstout', '/newlocation')
    location = nowplaying.utils.songpathsubst(config, '/songs/mysong')
    assert location == '/newlocation/mysong'


def test_songsubst2forward(bootstrap):
    ''' test file name substition1 '''
    config = bootstrap
    config.cparser.setValue('quirks/filesubst', True)
    config.cparser.setValue('quirks/slashmode', 'toback')
    location = nowplaying.utils.songpathsubst(config, '/songs/myband/mysong')
    assert location == '\\songs\\myband\\mysong'


def test_songsubst2backward(bootstrap):
    ''' test file name substition1 '''
    config = bootstrap
    config.cparser.setValue('quirks/filesubst', True)
    config.cparser.setValue('quirks/slashmode', 'toforward')
    location = nowplaying.utils.songpathsubst(config, '\\songs\\myband\\mysong')
    assert location == '/songs/myband/mysong'


def test_songsubst_tounix(bootstrap):
    ''' test file name substition1 '''
    config = bootstrap
    config.cparser.setValue('quirks/filesubst', True)
    config.cparser.setValue('quirks/filesubstin', 'Z:/Music')
    config.cparser.setValue('quirks/filesubstout', '/Music')
    config.cparser.setValue('quirks/slashmode', 'toforward')
    location = nowplaying.utils.songpathsubst(config, 'Z:\\Music\\Band\\Song')
    assert location == '/Music/Band/Song'


def test_songsubst_towindows(bootstrap):
    ''' test file name substition1 '''
    config = bootstrap
    config.cparser.setValue('quirks/filesubst', True)
    config.cparser.setValue('quirks/filesubstin', '\\Music')
    config.cparser.setValue('quirks/filesubstout', 'Z:\\Music')
    config.cparser.setValue('quirks/slashmode', 'toback')
    location = nowplaying.utils.songpathsubst(config, '/Music/Band/Song')
    assert location == 'Z:\\Music\\Band\\Song'


def test_basicstrip_explicitdash():
    ''' automated integration test '''
    metadata = {'title': 'Test - Explicit'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Test - Explicit'
    assert title == 'Test'


def test_basicstrip_dirtydash():
    ''' automated integration test '''
    metadata = {'title': 'Test - Dirty'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Test - Dirty'
    assert title == 'Test'


def test_basicstrip_cleandash():
    ''' automated integration test '''
    metadata = {'title': 'Test - Clean'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Test - Clean'
    assert title == 'Test'


def test_basicstrip_noclean():
    ''' automated integration test '''
    metadata = {'title': 'Clean'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Clean'
    assert title == 'Clean'


def test_basicstrip_cleanparens():
    ''' automated integration test '''
    metadata = {'title': 'Test (Clean)'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Test (Clean)'
    assert title == 'Test'


def test_basicstrip_cleansquareb():
    ''' automated integration test '''
    metadata = {'title': 'Test [Clean]'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Test [Clean]'
    assert title == 'Test'


def test_basicstrip_cleanextraparens():
    ''' automated integration test '''
    metadata = {'title': 'Test (Clean) (Single Mix)'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Test (Clean) (Single Mix)'
    assert title == 'Test (Single Mix)'


def test_basicstrip_ovm1():
    ''' automated integration test '''
    metadata = {'title': 'Test (Clean) (Official Music Video)'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Test (Clean) (Official Music Video)'
    assert title == 'Test'


def test_basicstrip_ovm2():
    ''' automated integration test '''
    metadata = {'title': 'Test (Clean) [official music video]'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Test (Clean) [official music video]'
    assert title == 'Test'


def test_basicstrip_ovm3():
    ''' automated integration test '''
    metadata = {'title': 'Clean [official music video]'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Clean [official music video]'
    assert title == 'Clean'


def test_basicstrip_doubleclean():
    ''' automated integration test '''
    metadata = {'title': 'Clean - Clean'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Clean - Clean'
    assert title == 'Clean'


def test_basicstrip_ovm4():
    ''' automated integration test '''
    metadata = {'title': 'Clean - Official Music Video'}
    title = nowplaying.utils.titlestripper_basic(title=metadata['title'])
    assert metadata['title'] == 'Clean - Official Music Video'
    assert title == 'Clean'


def test_image2png(getroot):
    ''' check png image conversion '''
    filename = getroot.joinpath('tests', 'images', '1x1.jpg')
    with open(filename, 'rb') as fhin:
        image = fhin.read()

    pngdata = nowplaying.utils.image2png(image)

    pngdata2 = nowplaying.utils.image2png(pngdata)
    assert pngdata.startswith(b'\211PNG\r\n\032\n')
    assert pngdata2 == pngdata


def test_image2avif(getroot):
    ''' check png image conversion '''
    filename = getroot.joinpath('tests', 'images', '1x1.jpg')
    with open(filename, 'rb') as fhin:
        image = fhin.read()

    avifdata = nowplaying.utils.image2avif(image)
    avifdata2 = nowplaying.utils.image2avif(avifdata)
    assert avifdata.startswith(b'\x00\x00\x00 ftypavif')
    assert avifdata2 == avifdata


def test_artist_variations1():
    ''' verify artist variation '''
    namelist = nowplaying.utils.artist_name_variations("The Call")
    assert namelist[0] == "the call"
    assert namelist[1] == "call"
    assert len(namelist) == 2


def test_artist_variations2():
    ''' verify artist variation '''
    namelist = nowplaying.utils.artist_name_variations("Prince")
    assert namelist[0] == "prince"
    assert len(namelist) == 1


def test_artist_variations3():
    ''' verify artist variation '''
    namelist = nowplaying.utils.artist_name_variations("Presidents of the United States of America")
    assert namelist[0] == "presidents of the united states of america"
    assert len(namelist) == 1


def test_artist_variations4():
    ''' verify artist variation '''
    namelist = nowplaying.utils.artist_name_variations("Grimes feat Janelle Monáe")
    assert namelist[0] == "grimes feat janelle monáe"
    assert namelist[1] == "grimes feat janelle monae"
    assert namelist[2] == "grimes"
    assert len(namelist) == 3


def test_artist_variations5():
    ''' verify artist variation '''
    namelist = nowplaying.utils.artist_name_variations("G feat J and featuring U")
    assert namelist[0] == "g feat j and featuring u"
    assert namelist[1] == "g"
    assert len(namelist) == 2


def test_artist_variations6():
    ''' verify artist variation '''
    namelist = nowplaying.utils.artist_name_variations("MӨЯIS BLΛK feat. grabyourface")
    assert namelist[0] == "mөяis blλk feat. grabyourface"
    assert namelist[1] == "moris blak feat. grabyourface"
    assert namelist[2] == "mөяis blλk feat grabyourface"
    assert namelist[3] == "moris blak feat grabyourface"
    assert namelist[4] == "mөяis blλk"
    assert namelist[5] == "moris blak"
    assert len(namelist) == 6


def test_artist_variations7():
    ''' verify artist variation '''
    namelist = nowplaying.utils.artist_name_variations("†HR33ΔM")
    assert namelist[0] == "†hr33δm"
    assert namelist[1] == "thr33am"
    assert namelist[2] == "hr33δm"
    assert namelist[3] == "hr33am"
    assert len(namelist) == 4


def test_artist_variations8():
    ''' verify artist variation '''
    namelist = nowplaying.utils.artist_name_variations("Ultra Naté")
    assert namelist[0] == "ultra naté"
    assert namelist[1] == "ultra nate"
    assert len(namelist) == 2


def test_artist_variations9():
    ''' verify artist variation '''
    namelist = nowplaying.utils.artist_name_variations("A★Teens")
    assert namelist[0] == "a★teens"
    assert namelist[1] == "a teens"  # less than ideal
    assert len(namelist) == 2


def test_safe_stopevent_check_normal():
    ''' Test safe_stopevent_check with normal stopevent behavior '''
    # Test normal case - stopevent not set
    mock_stopevent = Mock()
    mock_stopevent.is_set.return_value = False
    assert nowplaying.utils.safe_stopevent_check(mock_stopevent) is False

    # Test normal case - stopevent is set
    mock_stopevent.is_set.return_value = True
    assert nowplaying.utils.safe_stopevent_check(mock_stopevent) is True


def test_safe_stopevent_check_windows_shutdown_errors():
    ''' Test safe_stopevent_check handles Windows shutdown pipe errors gracefully '''
    # Test BrokenPipeError (Windows shutdown scenario)
    mock_stopevent = Mock()
    mock_stopevent.is_set.side_effect = BrokenPipeError("The pipe is being closed")
    result = nowplaying.utils.safe_stopevent_check(mock_stopevent)
    assert result is True, "BrokenPipeError should be treated as stop requested"

    # Test EOFError
    mock_stopevent.is_set.side_effect = EOFError("EOF error")
    result = nowplaying.utils.safe_stopevent_check(mock_stopevent)
    assert result is True, "EOFError should be treated as stop requested"

    # Test OSError
    mock_stopevent.is_set.side_effect = OSError("OS error")
    result = nowplaying.utils.safe_stopevent_check(mock_stopevent)
    assert result is True, "OSError should be treated as stop requested"


def test_safe_stopevent_check_windows_specific():
    ''' Test safe_stopevent_check specifically simulates Windows [WinError 232] scenario '''
    # This simulates the exact Windows error: BrokenPipeError [WinError 232]
    mock_stopevent = Mock()

    # Create a more realistic Windows BrokenPipeError
    windows_error = BrokenPipeError(232, "The pipe is being closed")
    mock_stopevent.is_set.side_effect = windows_error

    result = nowplaying.utils.safe_stopevent_check(mock_stopevent)
    assert result is True, "Windows BrokenPipeError [WinError 232] should be handled gracefully"

    # Verify the mock was called (showing the function tried to check stopevent)
    mock_stopevent.is_set.assert_called_once()


def test_safe_stopevent_check_preserves_other_exceptions():
    ''' Test that safe_stopevent_check only catches expected shutdown errors '''
    mock_stopevent = Mock()

    # Test that other exceptions are not caught (they should propagate)
    mock_stopevent.is_set.side_effect = ValueError("Some other error")

    try:
        nowplaying.utils.safe_stopevent_check(mock_stopevent)
        assert False, "ValueError should not be caught - it should propagate"
    except ValueError:
        # This is expected - ValueError should not be caught
        pass
