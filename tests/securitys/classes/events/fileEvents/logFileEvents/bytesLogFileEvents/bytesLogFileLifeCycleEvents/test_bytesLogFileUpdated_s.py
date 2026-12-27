"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileUpdated
    target = BytesLogFileTarget()
