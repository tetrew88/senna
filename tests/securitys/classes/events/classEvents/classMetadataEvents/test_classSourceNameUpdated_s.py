"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_classSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassSourceNameUpdated
    target = MainClassTarget()
