"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileDescriptionUpdated
    target = LogFileTarget()
