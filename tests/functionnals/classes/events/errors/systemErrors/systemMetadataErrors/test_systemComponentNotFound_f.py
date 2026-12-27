"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentNotFound
    target = SystemTarget()
