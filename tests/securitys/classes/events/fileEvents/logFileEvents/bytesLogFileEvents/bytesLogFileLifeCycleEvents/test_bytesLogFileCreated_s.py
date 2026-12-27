"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileCreated
    target = BytesLogFileTarget()
