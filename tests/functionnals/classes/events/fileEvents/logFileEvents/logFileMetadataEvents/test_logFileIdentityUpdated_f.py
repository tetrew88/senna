"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileIdentityUpdated
    target = LogFileTarget()
