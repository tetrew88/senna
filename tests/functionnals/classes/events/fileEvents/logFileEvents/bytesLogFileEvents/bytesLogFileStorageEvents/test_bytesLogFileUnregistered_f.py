"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileUnregistered
    target = BytesLogFileTarget()
