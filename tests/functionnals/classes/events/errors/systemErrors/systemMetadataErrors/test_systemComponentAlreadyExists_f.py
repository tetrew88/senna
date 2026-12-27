"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentAlreadyExists
    target = SystemTarget()
