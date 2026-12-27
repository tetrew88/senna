"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFilePriorityError
    target = BytesConfigFileTarget()
