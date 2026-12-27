"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileDisabled
    target = BytesLogFileTarget()
