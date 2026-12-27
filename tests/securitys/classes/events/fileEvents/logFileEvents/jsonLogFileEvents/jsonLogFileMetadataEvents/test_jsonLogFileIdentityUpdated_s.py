"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileIdentityUpdated
    target = JsonLogFileTarget()
