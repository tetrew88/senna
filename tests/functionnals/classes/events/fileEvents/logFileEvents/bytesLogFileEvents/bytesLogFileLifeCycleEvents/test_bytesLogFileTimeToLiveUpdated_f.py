"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileTimeToLiveUpdated
    target = BytesLogFileTarget()
