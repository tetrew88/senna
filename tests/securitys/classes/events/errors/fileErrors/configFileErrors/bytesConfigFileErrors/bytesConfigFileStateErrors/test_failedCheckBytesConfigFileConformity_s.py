"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedCheckBytesConfigFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileConformity
    target = BytesConfigFileTarget()
