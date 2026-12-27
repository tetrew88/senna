"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileRegistered
    target = BytesLogFileTarget()
