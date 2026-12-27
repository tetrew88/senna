"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedChangeBytesConfigFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBytesConfigFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBytesConfigFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBytesConfigFilePriority
    target = BytesConfigFileTarget()
