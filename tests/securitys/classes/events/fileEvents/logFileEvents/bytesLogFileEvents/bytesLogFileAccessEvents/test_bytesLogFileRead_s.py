"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileRead
    target = BytesLogFileTarget()
