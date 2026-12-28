"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessExtraDataUpdated
    target = SennaProcessTarget()
