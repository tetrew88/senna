"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileExtraDataUpdated
    target = LogFileTarget()
