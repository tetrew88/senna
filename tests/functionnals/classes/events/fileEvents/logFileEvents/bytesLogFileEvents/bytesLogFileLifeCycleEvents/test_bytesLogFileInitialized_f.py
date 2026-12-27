"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileInitialized
    target = BytesLogFileTarget()
