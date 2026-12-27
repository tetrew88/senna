"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileTimeToLiveResetted
    target = BytesLogFileTarget()
