"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileModificationDenied
    target = BytesLogFileTarget()
