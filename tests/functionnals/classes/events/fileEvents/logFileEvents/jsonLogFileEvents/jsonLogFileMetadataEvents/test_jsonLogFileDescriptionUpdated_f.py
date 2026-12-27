"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileDescriptionUpdated
    target = JsonLogFileTarget()
