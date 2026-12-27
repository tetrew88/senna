"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentReadOnlyError
    target = SystemComponentTarget()
