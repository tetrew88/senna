"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFilePriorityError
    target = JsonConfigFileTarget()
