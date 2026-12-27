"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileTimeToLiveResetted
    target = BytesLogFileTarget()
