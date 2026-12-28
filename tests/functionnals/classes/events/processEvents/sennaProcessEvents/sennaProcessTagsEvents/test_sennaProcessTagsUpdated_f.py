"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessTagsUpdated
    target = SennaProcessTarget()
