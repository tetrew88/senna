"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileSourceNameUpdated
    target = JsonLogFileTarget()
