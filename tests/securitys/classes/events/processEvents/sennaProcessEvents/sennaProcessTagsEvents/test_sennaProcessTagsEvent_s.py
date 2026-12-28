"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessTagsEvent
    target = SennaProcessTarget()
