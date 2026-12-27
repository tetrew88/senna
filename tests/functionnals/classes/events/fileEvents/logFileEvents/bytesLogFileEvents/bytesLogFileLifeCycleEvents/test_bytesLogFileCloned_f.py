"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileCloned
    target = BytesLogFileTarget()
