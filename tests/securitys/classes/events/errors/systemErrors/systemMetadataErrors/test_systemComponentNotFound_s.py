"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentNotFound
    target = SystemTarget()
