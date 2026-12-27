"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemComponentIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemComponentIdentity
    target = SystemComponentTarget()
