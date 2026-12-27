"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileInspected
    target = BytesLogFileTarget()
