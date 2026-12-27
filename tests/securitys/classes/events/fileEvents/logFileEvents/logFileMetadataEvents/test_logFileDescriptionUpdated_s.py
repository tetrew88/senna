"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileDescriptionUpdated
    target = LogFileTarget()
