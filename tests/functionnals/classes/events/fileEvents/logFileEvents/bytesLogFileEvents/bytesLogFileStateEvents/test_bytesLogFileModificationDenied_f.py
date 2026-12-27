"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileModificationDenied
    target = BytesLogFileTarget()
