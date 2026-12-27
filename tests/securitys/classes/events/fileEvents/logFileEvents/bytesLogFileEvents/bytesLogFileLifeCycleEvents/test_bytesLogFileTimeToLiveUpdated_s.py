"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileTimeToLiveUpdated
    target = BytesLogFileTarget()
