"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileRotated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileRotated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileRotated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileRotated
    target = BytesLogFileTarget()
