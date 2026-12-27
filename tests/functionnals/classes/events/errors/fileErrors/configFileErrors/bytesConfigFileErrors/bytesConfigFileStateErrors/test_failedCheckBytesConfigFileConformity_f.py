"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedCheckBytesConfigFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesConfigFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesConfigFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesConfigFileConformity
    target = BytesConfigFileTarget()
