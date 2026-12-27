"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileCreated
    target = BytesLogFileTarget()
