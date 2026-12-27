"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFileIdentity
    target = FileTarget()
