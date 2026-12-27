"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileExtraDataUpdated
    target = JsonLogFileTarget()
