"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentAlreadyExists
    target = SystemTarget()
