"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedCheckElementStorageConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckElementStorageConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckElementStorageConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckElementStorageConformity
    target = ElementStorageTarget()