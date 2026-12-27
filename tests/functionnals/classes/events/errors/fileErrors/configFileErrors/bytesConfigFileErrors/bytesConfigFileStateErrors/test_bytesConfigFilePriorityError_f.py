"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFilePriorityError
    target = BytesConfigFileTarget()
