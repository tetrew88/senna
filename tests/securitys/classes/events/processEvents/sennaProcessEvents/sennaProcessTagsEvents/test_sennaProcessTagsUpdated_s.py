"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessTagsUpdated
    target = SennaProcessTarget()
