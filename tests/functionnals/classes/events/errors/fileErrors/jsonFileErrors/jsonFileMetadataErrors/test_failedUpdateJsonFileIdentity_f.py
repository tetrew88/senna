"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonFileIdentity
    target = JsonFileTarget()
