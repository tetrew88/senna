"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileIdentityUpdated
    target = LogFileTarget()
