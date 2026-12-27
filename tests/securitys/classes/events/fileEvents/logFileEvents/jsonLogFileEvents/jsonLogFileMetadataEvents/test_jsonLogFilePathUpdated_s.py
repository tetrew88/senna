"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFilePathUpdated
    target = JsonLogFileTarget()
