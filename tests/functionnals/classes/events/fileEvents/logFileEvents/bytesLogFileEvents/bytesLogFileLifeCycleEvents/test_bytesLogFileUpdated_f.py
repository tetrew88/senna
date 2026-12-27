"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileUpdated
    target = BytesLogFileTarget()
