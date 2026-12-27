"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileExtraDataUpdated
    target = JsonLogFileTarget()
