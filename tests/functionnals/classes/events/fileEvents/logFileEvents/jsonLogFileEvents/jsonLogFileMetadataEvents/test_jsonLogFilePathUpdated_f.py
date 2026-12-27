"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFilePathUpdated
    target = JsonLogFileTarget()
