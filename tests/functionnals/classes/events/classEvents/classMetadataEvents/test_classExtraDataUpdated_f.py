"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_classExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassExtraDataUpdated
    target = MainClassTarget()
