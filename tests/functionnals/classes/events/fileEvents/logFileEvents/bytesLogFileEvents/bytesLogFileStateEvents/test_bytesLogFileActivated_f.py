"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileActivated
    target = BytesLogFileTarget()
