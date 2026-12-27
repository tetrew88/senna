"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileDescriptionUpdated
    target = JsonLogFileTarget()
