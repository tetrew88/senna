"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileSourceNameUpdated
    target = LogFileTarget()
