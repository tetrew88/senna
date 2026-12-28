"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessTagRemoved
    target = SennaProcessTarget()
