"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileExpired
    target = BytesLogFileTarget()
