"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedCheckElementStorageConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckElementStorageConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckElementStorageConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckElementStorageConformity
    target = ElementStorageTarget()